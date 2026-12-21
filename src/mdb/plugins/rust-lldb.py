from mdb.plugins import lldb


class LLDBBackend(lldb.LLDBBackend):
    @property
    def name(self) -> str:
        return "rust-lldb"

    @property
    def debug_command(self) -> str:
        return "rust-lldb --source-quietly --no-use-colors"
