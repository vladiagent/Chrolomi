vim.o.background = "dark"
vim.cmd("highlight clear")
vim.g.colors_name = "chrolomi-fern"
local hl = vim.api.nvim_set_hl
hl(0, "Normal", { fg = "#EAF0E8", bg = "#141815" })
hl(0, "NormalFloat", { fg = "#EAF0E8", bg = "#1F2521" })
hl(0, "FloatBorder", { fg = "#91A88E", bg = "#1F2521" })
hl(0, "WinSeparator", { fg = "#424D44" })
hl(0, "SignColumn", { fg = "#C2CCC2", bg = "#141815" })
hl(0, "LineNr", { fg = "#A0ADA2" })
hl(0, "CursorLine", { bg = "#1F2521" })
hl(0, "CursorLineNr", { fg = "#91A88E", bg = "#1F2521", bold = true })
hl(0, "Cursor", { fg = "#141815", bg = "#BED7B5" })
hl(0, "Visual", { fg = "#EAF0E8", bg = "#3D5545" })
hl(0, "Search", { fg = "#141815", bg = "#E1C88D" })
hl(0, "IncSearch", { fg = "#141815", bg = "#E9B18A" })
hl(0, "Pmenu", { fg = "#EAF0E8", bg = "#1F2521" })
hl(0, "PmenuSel", { fg = "#101810", bg = "#91A88E" })
hl(0, "StatusLine", { fg = "#EAF0E8", bg = "#282F2A" })
hl(0, "StatusLineNC", { fg = "#C2CCC2", bg = "#1F2521" })
hl(0, "TabLine", { fg = "#A0ADA2", bg = "#1F2521" })
hl(0, "TabLineSel", { fg = "#101810", bg = "#91A88E" })
hl(0, "Comment", { fg = "#A0ADA2", italic = true })
hl(0, "Constant", { fg = "#E9B18A" })
hl(0, "String", { fg = "#9FC59B" })
hl(0, "Character", { fg = "#9FC59B" })
hl(0, "Number", { fg = "#E9B18A" })
hl(0, "Boolean", { fg = "#D9A3BD" })
hl(0, "Identifier", { fg = "#EAF0E8" })
hl(0, "Function", { fg = "#98B8DB" })
hl(0, "Statement", { fg = "#BBA9D9" })
hl(0, "Keyword", { fg = "#BBA9D9" })
hl(0, "Operator", { fg = "#8EC9C2" })
hl(0, "PreProc", { fg = "#D9A3BD" })
hl(0, "Type", { fg = "#E1C88D" })
hl(0, "Special", { fg = "#8EC9C2" })
hl(0, "Delimiter", { fg = "#C2CCC2" })
hl(0, "Directory", { fg = "#98B8DB" })
hl(0, "NonText", { fg = "#A0ADA2" })
hl(0, "Title", { fg = "#91A88E", bold = true })
hl(0, "Todo", { fg = "#141815", bg = "#E1C88D", bold = true })
hl(0, "Error", { fg = "#E89996" })
hl(0, "ErrorMsg", { fg = "#E89996" })
hl(0, "WarningMsg", { fg = "#E1C88D" })
hl(0, "DiagnosticError", { fg = "#E89996" })
hl(0, "DiagnosticWarn", { fg = "#E1C88D" })
hl(0, "DiagnosticInfo", { fg = "#98B8DB" })
hl(0, "DiagnosticHint", { fg = "#8EC9C2" })
hl(0, "DiffAdd", { fg = "#9FC59B", bg = "#1F2521" })
hl(0, "DiffDelete", { fg = "#E89996", bg = "#1F2521" })
hl(0, "DiffChange", { fg = "#98B8DB", bg = "#1F2521" })
hl(0, "DiffText", { fg = "#EAF0E8", bg = "#3D5545" })
hl(0, "@variable", { fg = "#EAF0E8" })
hl(0, "@variable.parameter", { fg = "#E9B18A" })
hl(0, "@property", { fg = "#8EC9C2" })
hl(0, "@constructor", { fg = "#E1C88D" })
vim.g.terminal_color_0 = "#262D29"
vim.g.terminal_color_1 = "#E89996"
vim.g.terminal_color_2 = "#9FC59B"
vim.g.terminal_color_3 = "#E1C88D"
vim.g.terminal_color_4 = "#98B8DB"
vim.g.terminal_color_5 = "#BBA9D9"
vim.g.terminal_color_6 = "#8EC9C2"
vim.g.terminal_color_7 = "#D4DCD1"
vim.g.terminal_color_8 = "#94A298"
vim.g.terminal_color_9 = "#F5AFAC"
vim.g.terminal_color_10 = "#B9DCAC"
vim.g.terminal_color_11 = "#F0D99F"
vim.g.terminal_color_12 = "#B1CEEE"
vim.g.terminal_color_13 = "#D3BDED"
vim.g.terminal_color_14 = "#A5DFD5"
vim.g.terminal_color_15 = "#F5F8F3"
