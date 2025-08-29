# main.py

filename = input("Enter the filename: ").strip()

try:
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    new_text = text.upper()  # simple modification

    out_name = filename + ".modified.txt"
    with open(out_name, "w", encoding="utf-8") as f:
        f.write(new_text)

    print("✅ Done! Wrote:", out_name)

except FileNotFoundError:
    print("❌ That file doesn't exist. Check the name and try again.")
except PermissionError:
    print("❌ Permission problem. You might not be allowed to read/write here.")
except Exception as e:
    print("❌ Something went wrong:", e)
