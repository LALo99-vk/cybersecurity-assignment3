description = [[
Retrieves HTTP server information including headers and page title.
]]

author = "Student"
license = "Same as Nmap"
categories = {"default", "safe"}

portrule = function(host, port)
    return port.number == 80 or port.number == 8080
end

action = function(host, port)
    local http = require "http"
    local response = http.get(host, port, "/")

    if not response then
        return "No response received"
    end

    local result = {}

    -- Status code
    table.insert(result, "Status: " .. (response.status or "unknown"))

    -- Server header
    if response.header and response.header["server"] then
        table.insert(result, "Server: " .. response.header["server"])
    end

    -- Page title
    if response.body then
        local title = string.match(response.body, "<title>(.-)</title>")
        if title then
            table.insert(result, "Title: " .. title)
        end
    end

    return table.concat(result, "\n")
end
