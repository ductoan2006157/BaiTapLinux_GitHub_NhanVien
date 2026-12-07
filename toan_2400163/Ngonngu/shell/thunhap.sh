#!/bin/bash

FILE="$HOME/toan_2400163/dulieu/nhanvien.csv"

if [ ! -f "$FILE" ]; then
    echo "Khong tim thay file $FILE"
    exit 1
fi

awk -F',' 'NR > 1 {
    tong = $3 + $4
    print $1 " - Tong thu nhap: " tong
}' "$FILE"
