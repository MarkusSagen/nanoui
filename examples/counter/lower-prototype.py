"""Throwaway counter authoring experiment. Run next to authoring.prototype."""
from pathlib import Path
import json
import shlex

source = Path(__file__).with_name("authoring.prototype")
lines = ['const ui = @import("nanoui").ui;', "", "pub fn view(s: anytype, c: *ui.Context) void {"]
for lineno, line in enumerate(source.read_text().splitlines(), 1):
    tokens = shlex.split(line)
    match tokens:
        case ["column"]:
            lines += ["    ui.column(c, .{ .width = .fill, .height = .fill, .align_items = .center, .justify = .center, .gap = 16 });", "    defer ui.end(c);"]
        case ["row"]:
            lines += ["    ui.row(c, .{ .gap = 8 });", "    defer ui.end(c);"]
        case ["value"]:
            lines += ['    ui.textf(c, .{ .size = 56, .weight = .bold }, "{d}", .{s.n});']
        case ["button", key, label, action] if action.isidentifier():
            extra = {"increment": ", .variant = .primary", "reset": ", .variant = .ghost, .disabled = s.n == 0"}.get(action, "")
            lines += [f"    ui.key(c, {json.dumps(key, ensure_ascii=False)});",
                      f"    if (ui.button(c, {json.dumps(label, ensure_ascii=False)}, .{{ .size = 16{extra} }}).clicked) s.{action}();"]
        case _:
            raise SystemExit(f"{source.name}:{lineno}: unsupported counter declaration")
lines += ["}"]
source.with_name("authoring-generated.zig").write_text("\n".join(lines) + "\n")
