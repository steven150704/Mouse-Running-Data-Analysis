# Merge the channel-separated Excel workbooks produced by the preprocessing
# notebook into one chronologically sorted workbook. Raw data is not included.

import pandas as pd
from pathlib import Path

# The preprocessing notebook writes the channel-separated workbooks to
# data/ at the repository root, which is also where the main notebook reads its input.
# Resolving relative to this script makes the command independent of cwd.
folder = Path(__file__).resolve().parent.parent / "data"
output_file = folder / "combined_channels.xlsx"

# Select only the intermediate workbooks, not the original dated exports,
# Excel lock files, or this script's own output.
files = sorted(
    f for f in folder.glob("day_*_channels_seperated.xlsx")
    if not f.name.startswith("~$") and f != output_file
)
if not files:
    raise FileNotFoundError(
        f"No channel-separated Excel exports found in {folder}. "
        "Run the preprocessing notebook first and check the folder path."
    )

sheet_names = [f"Channel_{i}" for i in range(1, 11)]
columns = ["Int", "Ch", "Date", "Time", "Wheel (counts)", "Wheel Accum (counts)"]
combined_data = {name: [] for name in sheet_names}

for file in files:
    with pd.ExcelFile(file, engine="openpyxl") as workbook:
        missing = set(sheet_names) - set(workbook.sheet_names)
        if missing:
            raise ValueError(f"{file.name} is missing sheets: {', '.join(sorted(missing))}")
        for sheet_name in sheet_names:
            print(f"Reading {sheet_name} from {file.name}")
            df = workbook.parse(sheet_name)
            if len(df.columns) != len(columns):
                raise ValueError(f"{file.name}: {sheet_name} does not have the expected six columns")
            df.columns = columns
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.strftime("%m/%d/%Y")
            combined_data[sheet_name].append(df)

# Combine and sort the corresponding channel records.
for sheet_name in sheet_names:
    df = pd.concat(combined_data[sheet_name], ignore_index=True)
    df["Datetime"] = pd.to_datetime(
        df["Date"].astype(str) + " " + df["Time"].astype(str),
        format="%m/%d/%Y %H:%M:%S", errors="coerce"
    )
    df = df.sort_values("Datetime").drop(columns="Datetime")
    combined_data[sheet_name] = df

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    for sheet_name, df in combined_data.items():
        df.to_excel(writer, sheet_name=sheet_name, index=False)

print(f"\nDone. Combined workbook saved to:\n{output_file}")
