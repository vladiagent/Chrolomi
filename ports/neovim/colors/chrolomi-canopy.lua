vim.o.background = "dark"
vim.cmd("highlight clear")
vim.g.colors_name = "chrolomi-canopy"
local hl = vim.api.nvim_set_hl
hl(0, "Normal", { fg = "#E1F0E9", bg = "#0D1716" })
hl(0, "NormalFloat", { fg = "#E1F0E9", bg = "#142421" })
hl(0, "FloatBorder", { fg = "#82B59E", bg = "#142421" })
hl(0, "WinSeparator", { fg = "#39544A" })
hl(0, "SignColumn", { fg = "#B1CAC1", bg = "#0D1716" })
hl(0, "LineNr", { fg = "#92B0A4" })
hl(0, "CursorLine", { bg = "#142421" })
hl(0, "CursorLineNr", { fg = "#82B59E", bg = "#142421", bold = true })
hl(0, "Cursor", { fg = "#0D1716", bg = "#9DDEC1" })
hl(0, "Visual", { fg = "#E1F0E9", bg = "#2A5148" })
hl(0, "Search", { fg = "#0D1716", bg = "#E1C782" })
hl(0, "IncSearch", { fg = "#0D1716", bg = "#DDA379" })
hl(0, "Pmenu", { fg = "#E1F0E9", bg = "#142421" })
hl(0, "PmenuSel", { fg = "#081A14", bg = "#82B59E" })
hl(0, "StatusLine", { fg = "#E1F0E9", bg = "#1C302B" })
hl(0, "StatusLineNC", { fg = "#B1CAC1", bg = "#142421" })
hl(0, "TabLine", { fg = "#92B0A4", bg = "#142421" })
hl(0, "TabLineSel", { fg = "#081A14", bg = "#82B59E" })
hl(0, "Comment", { fg = "#92B0A4", italic = true })
hl(0, "Constant", { fg = "#DDA379" })
hl(0, "String", { fg = "#8FC595" })
hl(0, "Character", { fg = "#8FC595" })
hl(0, "Number", { fg = "#DDA379" })
hl(0, "Boolean", { fg = "#D698B3" })
hl(0, "Identifier", { fg = "#E1F0E9" })
hl(0, "Function", { fg = "#8FB6D8" })
hl(0, "Statement", { fg = "#B4A6D7" })
hl(0, "Keyword", { fg = "#B4A6D7" })
hl(0, "Operator", { fg = "#7AC7C7" })
hl(0, "PreProc", { fg = "#D698B3" })
hl(0, "Type", { fg = "#E1C782" })
hl(0, "Special", { fg = "#7AC7C7" })
hl(0, "Delimiter", { fg = "#B1CAC1" })
hl(0, "Directory", { fg = "#8FB6D8" })
hl(0, "NonText", { fg = "#92B0A4" })
hl(0, "Title", { fg = "#82B59E", bold = true })
hl(0, "Todo", { fg = "#0D1716", bg = "#E1C782", bold = true })
hl(0, "Error", { fg = "#E79389" })
hl(0, "ErrorMsg", { fg = "#E79389" })
hl(0, "WarningMsg", { fg = "#E1C782" })
hl(0, "DiagnosticError", { fg = "#E79389" })
hl(0, "DiagnosticWarn", { fg = "#E1C782" })
hl(0, "DiagnosticInfo", { fg = "#8FB6D8" })
hl(0, "DiagnosticHint", { fg = "#7AC7C7" })
hl(0, "DiffAdd", { fg = "#8FC595", bg = "#142421" })
hl(0, "DiffDelete", { fg = "#E79389", bg = "#142421" })
hl(0, "DiffChange", { fg = "#8FB6D8", bg = "#142421" })
hl(0, "DiffText", { fg = "#E1F0E9", bg = "#2A5148" })
hl(0, "@variable", { fg = "#E1F0E9" })
hl(0, "@variable.parameter", { fg = "#DDA379" })
hl(0, "@property", { fg = "#7AC7C7" })
hl(0, "@constructor", { fg = "#E1C782" })
vim.g.terminal_color_0 = "#1A2E29"
vim.g.terminal_color_1 = "#E79389"
vim.g.terminal_color_2 = "#8FC595"
vim.g.terminal_color_3 = "#E1C782"
vim.g.terminal_color_4 = "#8FB6D8"
vim.g.terminal_color_5 = "#B4A6D7"
vim.g.terminal_color_6 = "#7AC7C7"
vim.g.terminal_color_7 = "#C4DAD1"
vim.g.terminal_color_8 = "#89A89F"
vim.g.terminal_color_9 = "#F4A69E"
vim.g.terminal_color_10 = "#A7DEAE"
vim.g.terminal_color_11 = "#F1D794"
vim.g.terminal_color_12 = "#A6CEF2"
vim.g.terminal_color_13 = "#CBBCEB"
vim.g.terminal_color_14 = "#94E0DE"
vim.g.terminal_color_15 = "#ECADC4"
