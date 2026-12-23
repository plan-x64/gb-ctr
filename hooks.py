"""MkDocs hooks: generate assets, fill in build info, resolve opcode links, size images."""
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.utils import get_relative_url

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
import gen  # noqa: E402

IMG = re.compile(r"<img\b[^>]*>")


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], cwd=gen.ROOT, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else "unknown"


def on_config(config):
    """Same draft and revision rules as the `inputs` task in mise.toml; both can be overridden."""
    draft = os.environ.get("GBCTR_DRAFT", "true") == "true"
    default = (f"{git('rev-parse', '--abbrev-ref', 'HEAD')}-{git('rev-list', '--count', 'HEAD')}"
               f"[{git('rev-parse', '--short', 'HEAD')}]" if draft else git("rev-list", "--count", "main"))
    config.extra["draft"] = draft
    config.extra["revision"] = os.environ.get("GBCTR_REVISION") or default
    today = date.today()
    config.extra["date"] = f"{today:%B} {today.day}, {today.year}"
    return config


def on_pre_build(config):
    try:
        gen.generate()
    except gen.GenError as error:
        raise PluginError(str(error))


def on_page_content(html, page, config, files):
    targets, _ = gen.heading_targets() if 'href="op:' in html else ({}, None)

    def opcode_link(match):
        category = match[1]
        if category not in gen.opcodes()["categories"]:
            raise PluginError(f"{page.file.src_uri}: unknown opcode category op:{category}")
        path, _, anchor = gen.resolve_op(category, targets).partition("#")
        url = get_relative_url(files.get_file_from_path(path).url, page.url)
        return f'href="{url}{"#" + anchor if anchor else ""}"'

    def sized_image(match):
        """Reserve the image's space, so that jumping to an anchor lands in the right place."""
        tag = match[0]
        src = re.search(r'src="([^":]+\.svg)"', tag)
        if not src or " width=" in tag:
            return tag
        path = Path(os.path.normpath(Path(config.site_dir, page.url, src[1]))).relative_to(config.site_dir)
        source = files.get_file_from_path(path.as_posix())
        size = source and re.search(r'<svg[^>]*? width="([\d.]+)(?:px)?"[^>]*? height="([\d.]+)(?:px)?"',
                                    Path(source.abs_src_path).read_text())
        return tag.replace("<img", f'<img width="{size[1]}" height="{size[2]}"', 1) if size else tag

    html = re.sub(r'href="op:(\w+)"', opcode_link, html)
    return IMG.sub(sized_image, html)
