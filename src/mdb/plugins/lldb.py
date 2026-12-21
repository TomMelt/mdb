from mdb.backend import DebugBackend


class LLDBBackend(DebugBackend):
    @property
    def name(self) -> str:
        return "lldb"

    @property
    def debug_command(self) -> str:
        return "lldb --source-quietly --no-use-colors"

    @property
    def argument_separator(self) -> str:
        return "--"

    @property
    def prompt_string(self) -> str:
        return r"\(lldb\)"

    @property
    def default_options(self) -> list[str]:
        return ["b main"]

    @property
    def start_command(self) -> str:
        return "run"

    @property
    def float_regex(self) -> str:
        return r"\d+ = ([+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?)"

    def completion_command(self, command: str) -> str:
        # LLDB returns the common suffix first, then individual word matches.
        # Encode user input so LLDB and Python both treat it as data.
        line = command.encode()
        return (
            f"script _mdb_line = bytes.fromhex('{line.hex()}').decode(); "
            "_mdb_matches = lldb.SBStringList(); "
            "_mdb_count = lldb.debugger.GetCommandInterpreter().HandleCompletion("
            f"_mdb_line, {len(line)}, 0, -1, _mdb_matches); "
            "print(*(_mdb_line[:_mdb_line.rfind(' ') + 1] + m "
            "for m in list(_mdb_matches)[1:]), sep='\\n')"
        )

    def runtime_options(self, opts: dict[str, str]) -> list[str]:
        return []
