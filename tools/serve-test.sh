#!/bin/sh
# เปิดเว็บทดสอบในเครื่อง: sh tools/serve-test.sh แล้วเปิด http://localhost:8000
cd "$(dirname "$0")/.." && python3 -m http.server 8000
