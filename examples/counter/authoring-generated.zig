const ui = @import("nanoui").ui;

pub fn view(s: anytype, c: *ui.Context) void {
    ui.column(c, .{ .width = .fill, .height = .fill, .align_items = .center, .justify = .center, .gap = 16 });
    defer ui.end(c);
    ui.textf(c, .{ .size = 56, .weight = .bold }, "{d}", .{s.n});
    ui.row(c, .{ .gap = 8 });
    defer ui.end(c);
    ui.key(c, "less");
    if (ui.button(c, "−", .{ .size = 16 }).clicked) s.decrement();
    ui.key(c, "more");
    if (ui.button(c, "Increment", .{ .size = 16, .variant = .primary }).clicked) s.increment();
    ui.key(c, "reset");
    if (ui.button(c, "Reset", .{ .size = 16, .variant = .ghost, .disabled = s.n == 0 }).clicked) s.reset();
}
