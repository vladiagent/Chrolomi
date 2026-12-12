vim.o.background = "dark"
vim.cmd("highlight clear")
vim.g.colors_name = "chrolomi-midnight"
local hl = vim.api.nvim_set_hl
hl(0, "Normal", { fg = "#DDE3E4", bg = "#030405" })
hl(0, "NormalFloat", { fg = "#DDE3E4", bg = "#0E1012" })
hl(0, "FloatBorder", { fg = "#93AFA3", bg = "#0E1012" })
hl(0, "WinSeparator", { fg = "#353B3E" })
hl(0, "SignColumn", { fg = "#B5BEC4", bg = "#030405" })
hl(0, "LineNr", { fg = "#939EA4" })
hl(0, "CursorLine", { bg = "#0E1012" })
hl(0, "CursorLineNr", { fg = "#93AFA3", bg = "#0E1012", bold = true })
hl(0, "Cursor", { fg = "#030405", bg = "#ABCFBD" })
hl(0, "Visual", { fg = "#DDE3E4", bg = "#314744" })
hl(0, "Search", { fg = "#030405", bg = "#D1BC8B" })
hl(0, "IncSearch", { fg = "#030405", bg = "#DCAC8F" })
hl(0, "Pmenu", { fg = "#DDE3E4", bg = "#0E1012" })
hl(0, "PmenuSel", { fg = "#060E0B", bg = "#93AFA3" })
hl(0, "StatusLine", { fg = "#DDE3E4", bg = "#181B1E" })
hl(0, "StatusLineNC", { fg = "#B5BEC4", bg = "#0E1012" })
hl(0, "TabLine", { fg = "#939EA4", bg = "#0E1012" })
hl(0, "TabLineSel", { fg = "#060E0B", bg = "#93AFA3" })
hl(0, "Comment", { fg = "#939EA4", italic = true })
hl(0, "Constant", { fg = "#DCAC8F" })
hl(0, "String", { fg = "#97B69A" })
hl(0, "Character", { fg = "#97B69A" })
hl(0, "Number", { fg = "#DCAC8F" })
hl(0, "Boolean", { fg = "#D29EBC" })
hl(0, "Identifier", { fg = "#DDE3E4" })
hl(0, "Function", { fg = "#91AED6" })
hl(0, "Statement", { fg = "#B6A5D3" })
hl(0, "Keyword", { fg = "#B6A5D3" })
hl(0, "Operator", { fg = "#89BCBC" })
hl(0, "PreProc", { fg = "#D29EBC" })
hl(0, "Type", { fg = "#D1BC8B" })
hl(0, "Special", { fg = "#89BCBC" })
hl(0, "Delimiter", { fg = "#B5BEC4" })
hl(0, "Directory", { fg = "#91AED6" })
hl(0, "NonText", { fg = "#939EA4" })
hl(0, "Title", { fg = "#93AFA3", bold = true })
hl(0, "Todo", { fg = "#030405", bg = "#D1BC8B", bold = true })
hl(0, "Error", { fg = "#D88E94" })
hl(0, "ErrorMsg", { fg = "#D88E94" })
hl(0, "WarningMsg", { fg = "#D1BC8B" })
hl(0, "DiagnosticError", { fg = "#D88E94" })
hl(0, "DiagnosticWarn", { fg = "#D1BC8B" })
hl(0, "DiagnosticInfo", { fg = "#91AED6" })
hl(0, "DiagnosticHint", { fg = "#89BCBC" })
hl(0, "DiffAdd", { fg = "#97B69A", bg = "#0E1012" })
hl(0, "DiffDelete", { fg = "#D88E94", bg = "#0E1012" })
hl(0, "DiffChange", { fg = "#91AED6", bg = "#0E1012" })
hl(0, "DiffText", { fg = "#DDE3E4", bg = "#314744" })
hl(0, "@variable", { fg = "#DDE3E4" })
hl(0, "@variable.parameter", { fg = "#DCAC8F" })
hl(0, "@property", { fg = "#89BCBC" })
hl(0, "@constructor", { fg = "#D1BC8B" })
vim.g.terminal_color_0 = "#191C20"
vim.g.terminal_color_1 = "#D88E94"
vim.g.terminal_color_2 = "#97B69A"
vim.g.terminal_color_3 = "#D1BC8B"
vim.g.terminal_color_4 = "#91AED6"
vim.g.terminal_color_5 = "#B6A5D3"
vim.g.terminal_color_6 = "#89BCBC"
vim.g.terminal_color_7 = "#C9D0D6"
vim.g.terminal_color_8 = "#88959C"
vim.g.terminal_color_9 = "#EAADB1"
vim.g.terminal_color_10 = "#AFCFAF"
vim.g.terminal_color_11 = "#E2D19E"
vim.g.terminal_color_12 = "#ACC7E7"
vim.g.terminal_color_13 = "#C9B9EE"
vim.g.terminal_color_14 = "#A3D4D4"
vim.g.terminal_color_15 = "#E9EEEF"
