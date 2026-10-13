import os, glob

folder = "./"
data = {}

# Намира файловете в папката и на 1 ниво под нея
for path in glob.glob(f"{folder}/*") + glob.glob(f"{folder}/*/*"):
    if os.path.isfile(path) and not path.endswith("report.txt"):
        ext = os.path.splitext(path)[1] or "no_ext"
        if ext not in data:
            data[ext] = []  # създаваме празен списък, ако разширението се среща за първи път

        data[ext].append(os.path.basename(path))

# Записва резултата в report.txt
with open(f"{folder}/report.txt", "w") as f:
    for ext in sorted(data):
        f.write(f"{ext}\n")
        for name in sorted(data[ext]):
            f.write(f"  - - - {name}\n")
