-- Shows a page's `verified:` date (front matter) at its top: the last time
-- someone checked the page against the current setup. tools/check-verified.py
-- (weekly CI) flags pages not verified for six months.
function Pandoc(doc)
  local v = doc.meta.verified
  if v then
    local text = pandoc.utils.stringify(v)
    local note = pandoc.Div(
      pandoc.Para({pandoc.Emph({pandoc.Str("Last verified " .. text .. ".")})}),
      {class = "verified"})
    table.insert(doc.blocks, 1, note)
  end
  return doc
end
