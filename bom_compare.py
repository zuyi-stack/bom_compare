{
  "columns": {
    "bom1": {
      "ref":     ["位号", "REF", "Reference", "Designator", "RefDes", "Reference Designator"],
      "mpn":     ["物料编码", "MPN", "Part Number", "料号", "P/N", "PartNo"],
      "spec":    ["规格值", "规格", "Value", "Spec", "参数", "阻容值"],
      "package": ["封装", "Package", "Footprint", "Pkg"],
      "qty":     ["数量", "Qty", "Quantity", "用量"],
      "dnp":     ["DNP", "不贴", "NC", "Do Not Populate", "是否贴片"],
      "alt_mpn": ["替代料号", "替代料", "Alt", "Alt MPN", "Second Source"]
    },
    "bom2": {
      "ref":     ["位号", "REF", "Reference", "Designator", "RefDes"],
      "mpn":     ["物料编码", "MPN", "Part Number", "料号", "P/N"],
      "spec":    ["规格值", "规格", "Value", "Spec"],
      "package": ["封装", "Package", "Footprint", "Pkg"],
      "qty":     ["数量", "Qty", "Quantity"],
      "dnp":     ["DNP", "不贴", "NC"],
      "alt_mpn": ["替代料号", "替代料", "Alt", "Alt MPN"]
    }
  },
  "dnp_true_values": ["Y", "YES", "1", "TRUE", "DNP", "不贴", "是", "NC", "X", "T"],
  "swap_groups": [
    ["R1", "R2"],
    ["C1", "C2"]
  ],
  "options": {
    "ignore_package": false,
    "ignore_spec": false,
    "ignore_dnp": false
  }
}
