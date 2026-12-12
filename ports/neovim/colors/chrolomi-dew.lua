vim.o.background = "light"
vim.cmd("highlight clear")
vim.g.colors_name = "chrolomi-dew"
local hl = vim.api.nvim_set_hl
hl(0, "Normal", { fg = "#233329", bg = "#F3F6F0" })
hl(0, "NormalFloat", { fg = "#233329", bg = "#FAFCF8" })
hl(0, "FloatBorder", { fg = "#46694D", bg = "#FAFCF8" })
hl(0, "WinSeparator", { fg = "#B5C5B6" })
hl(0, "SignColumn", { fg = "#3F5047", bg = "#F3F6F0" })
hl(0, "LineNr", { fg = "#56665A" })
hl(0, "CursorLine", { bg = "#FAFCF8" })
hl(0, "CursorLineNr", { fg = "#46694D", bg = "#FAFCF8", bold = true })
hl(0, "Cursor", { fg = "#F3F6F0", bg = "#365E43" })
hl(0, "Visual", { fg = "#233329", bg = "#C4DCC7" })
hl(0, "Search", { fg = "#F3F6F0", bg = "#805E15" })
hl(0, "IncSearch", { fg = "#F3F6F0", bg = "#964B25" })
hl(0, "Pmenu", { fg = "#233329", bg = "#FAFCF8" })
hl(0, "PmenuSel", { fg = "#F9FCF6", bg = "#46694D" })
hl(0, "StatusLine", { fg = "#233329", bg = "#E8EEE5" })
hl(0, "StatusLineNC", { fg = "#3F5047", bg = "#FAFCF8" })
hl(0, "TabLine", { fg = "#56665A", bg = "#FAFCF8" })
hl(0, "TabLineSel", { fg = "#F9FCF6", bg = "#46694D" })
hl(0, "Comment", { fg = "#56665A", italic = true })
hl(0, "Constant", { fg = "#964B25" })
hl(0, "String", { fg = "#346B48" })
hl(0, "Character", { fg = "#346B48" })
hl(0, "Number", { fg = "#964B25" })
hl(0, "Boolean", { fg = "#944369" })
hl(0, "Identifier", { fg = "#233329" })
hl(0, "Function", { fg = "#395E94" })
hl(0, "Statement", { fg = "#74518C" })
hl(0, "Keyword", { fg = "#74518C" })
hl(0, "Operator", { fg = "#206C72" })
hl(0, "PreProc", { fg = "#944369" })
hl(0, "Type", { fg = "#805E15" })
hl(0, "Special", { fg = "#206C72" })
hl(0, "Delimiter", { fg = "#3F5047" })
hl(0, "Directory", { fg = "#395E94" })
hl(0, "NonText", { fg = "#56665A" })
hl(0, "Title", { fg = "#46694D", bold = true })
hl(0, "Todo", { fg = "#F3F6F0", bg = "#805E15", bold = true })
hl(0, "Error", { fg = "#A03F48" })
hl(0, "ErrorMsg", { fg = "#A03F48" })
hl(0, "WarningMsg", { fg = "#805E15" })
hl(0, "DiagnosticError", { fg = "#A03F48" })
hl(0, "DiagnosticWarn", { fg = "#805E15" })
hl(0, "DiagnosticInfo", { fg = "#395E94" })
hl(0, "DiagnosticHint", { fg = "#206C72" })
hl(0, "DiffAdd", { fg = "#346B48", bg = "#FAFCF8" })
hl(0, "DiffDelete", { fg = "#A03F48", bg = "#FAFCF8" })
hl(0, "DiffChange", { fg = "#395E94", bg = "#FAFCF8" })
hl(0, "DiffText", { fg = "#233329", bg = "#C4DCC7" })
hl(0, "@variable", { fg = "#233329" })
hl(0, "@variable.parameter", { fg = "#964B25" })
hl(0, "@property", { fg = "#206C72" })
hl(0, "@constructor", { fg = "#805E15" })
vim.g.terminal_color_0 = "#25342F"
vim.g.terminal_color_1 = "#A03F48"
vim.g.terminal_color_2 = "#346B48"
vim.g.terminal_color_3 = "#805E15"
vim.g.terminal_color_4 = "#395E94"
vim.g.terminal_color_5 = "#74518C"
vim.g.terminal_color_6 = "#206C72"
vim.g.terminal_color_7 = "#D1DCD1"
vim.g.terminal_color_8 = "#56665A"
vim.g.terminal_color_9 = "#B43649"
vim.g.terminal_color_10 = "#227040"
vim.g.terminal_color_11 = "#90540A"
vim.g.terminal_color_12 = "#265EAB"
vim.g.terminal_color_13 = "#80429C"
vim.g.terminal_color_14 = "#006E77"
vim.g.terminal_color_15 = "#FDFEFC"
