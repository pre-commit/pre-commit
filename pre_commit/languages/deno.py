from __future__ import annotations

from pre_commit import lang_base
from pre_commit.prefix import Prefix
from pre_commit.util import cmd_output_b

ENVIRONMENT_DIR = None
get_default_version = lang_base.basic_get_default_version
install_environment = lang_base.no_install
in_env = lang_base.no_env
run_hook = lang_base.basic_run_hook


def health_check(prefix: Prefix, language_version: str) -> str | None:
    retcode, _, _ = cmd_output_b('deno', '--version', check=False)
    if retcode != 0:
        return f'`deno --version` returned {retcode}'
    return None
