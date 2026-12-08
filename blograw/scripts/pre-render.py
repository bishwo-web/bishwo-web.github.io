#!/usr/bin/env python3
"""Run Blogkit's pre-render hook with Bengali month names (the extension itself is left untouched)."""
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
script = Path(__file__).resolve().parent.parent / "_extensions/statmania/blogkit/build_site_data.py"
spec = importlib.util.spec_from_file_location("build_site_data", script)
blogkit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blogkit)

MONTHS = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন",
          "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
blogkit.MONTHS = MONTHS
blogkit.main()

js = blogkit.output_dir() / "blogkit.js"
text = re.sub(r"var MONTHS = \[.*?\];",
                  lambda m: "var MONTHS = " + json.dumps(MONTHS, ensure_ascii=False) + ";",
                  js.read_text(encoding="utf-8"), count=1, flags=re.S)
# blogkit.js finds the byline by its heading text, which is Bengali here (_quarto.yml `language:`)
text = text.replace("/^authors?$/i", "/^(authors?|লেখক)$/i")
js.write_text(text, encoding="utf-8")
