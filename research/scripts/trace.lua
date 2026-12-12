-- Traçage des accès mémoire à la demande (repris d'Attack of the Saiyans). Piloté par research/scripts/trace.py :
-- remote/trace_on.txt contient une ligne par adresse, « R 020CACEC » (lecture), « W 020CACEC » (écriture) ou
-- « X 02076620 » (exécution). Tant que ce fichier existe, chaque accès nouveau (même pc / lr) est écrit dans
-- remote/trace.txt avec l'image, le registre pc (r15, l'instruction en cours), lr (r14, d'où vient l'appel) et r0–r6
-- (arguments des fonctions : r0, r1… à l'entrée d'une fonction tracée en « X »).
-- Cœurs : melonDS (DS) a les rappels mémoire et les registres « ARM9 rN ». Encore (3DS) n'exporte ni rappels ni
-- registres (lu dans encore.dll, #18) : si le cœur refuse, la raison est écrite dans trace.txt ; utiliser alors
-- l'ordre « watch » de remote.lua (image où la valeur change) et la lecture du code ARM11.
-- Dossier du script (ie3_research\), trouvé d'après son propre emplacement : aucun nom d'utilisateur en dur.
local HERE = (debug.getinfo(1, "S").source:match("^@?(.*[/\\])") or ""):gsub("\\", "/")
local DIR = HERE .. "remote/"
local f = io.open(DIR .. "trace.txt", "w")
local enabled = false
local current = nil -- contenu de trace_on.txt actuellement appliqué
local seen = {}
local names = {}
local function registers()
    local ok, r = pcall(emu.getregisters)
    if not ok or r == nil then
        return {}
    end
    return r
end
-- Préfixe des registres du processeur principal : « ARM9 r15 » (melonDS), sinon « r15 » ou autre (à lire en jeu).
local function reg(r, n)
    return r["ARM9 r" .. n] or r["ARM11 r" .. n] or r["r" .. n] or r["R" .. n] or -1
end
local function cb(kind, address)
    return function(addr, val, flags)
        local r = registers()
        local p, lr = reg(r, 15), reg(r, 14)
        local key = kind .. address .. ":" .. p .. ":" .. lr
        if not seen[key] then
            seen[key] = true
            local regs = {}
            for i = 0, 6 do regs[#regs + 1] = string.format("r%d %08X", i, math.max(reg(r, i), 0)) end
            f:write(string.format("%s %08X frame %d pc %08X lr %08X val %08X %s\n", kind, address, emu.framecount(), p, lr,
                val or 0, table.concat(regs, " ")))
            f:flush()
        end
    end
end
event.onframeend(function()
    local g = io.open(DIR .. "trace_on.txt", "r")
    if g then
        local content = g:read("a")
        g:close()
        if enabled and content ~= current then
            -- nouvelle liste d'adresses : on retire l'ancienne avant de poser la nouvelle
            for _, name in ipairs(names) do event.unregisterbyname(name) end
            enabled = false
        end
        if not enabled then
            enabled = true; current = content; seen = {}; names = {}
            for line in content:gmatch("[^\r\n]+") do
                local kind, hex = string.match(line, "^(%a)%s+(%x+)")
                if kind then
                    local address = tonumber(hex, 16)
                    local name = "tr" .. kind .. hex
                    local hook = (kind == "R" and event.on_bus_read) or (kind == "X" and event.on_bus_exec)
                                 or event.on_bus_write
                    local ok, problem = pcall(hook, cb(kind, address), address, name)
                    if ok then
                        names[#names + 1] = name
                    else
                        f:write("ERREUR " .. line .. " : " .. tostring(problem) .. "\n"); f:flush()
                    end
                end
            end
            f:write("ON " .. emu.framecount() .. "\n"); f:flush()
        end
    elseif enabled then
        enabled = false; current = nil
        for _, name in ipairs(names) do event.unregisterbyname(name) end
        f:write("OFF " .. emu.framecount() .. "\n"); f:flush()
    end
end)
print("Traçage prêt. Dossier : " .. DIR)
