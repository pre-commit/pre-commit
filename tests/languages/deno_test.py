from __future__ import annotations

from unittest import mock

from pre_commit.languages import deno
from pre_commit.util import cmd_output_b
from testing.language_helpers import run_language


def test_deno_language_runs_system_commands(tmp_path):
    assert run_language(tmp_path, deno, 'echo hello') == (0, b'hello\n')


def test_deno_health_check():
    with mock.patch.object(deno, 'cmd_output_b', return_value=(0, b'Deno 2.0.0\n', b'')):
        assert deno.health_check(None, 'system') is None
    with mock.patch.object(deno, 'cmd_output_b', return_value=(127, b'', b'')):
        assert deno.health_check(None, 'system') == '`deno --version` returned 127'
