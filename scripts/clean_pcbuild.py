import pandas as pd

path = 'tests/pcbuild.csv'
raw = pd.read_csv(path, header=None, dtype=str)

header_row_idx = 3  # use row 4 as header (0-based index)
header = raw.iloc[header_row_idx].fillna('').astype(str).str.strip().str.replace(r"\s+", " ", regex=True)

df = raw.iloc[header_row_idx + 1 :].copy()
df.columns = header

rows_to_remove_1based = [5, 15, 23, 31, 36, 40, 43, 47]
rows_to_drop = [r - 1 for r in rows_to_remove_1based]

# drop last row (totals)
last_raw_index = raw.index[-1]
if last_raw_index not in rows_to_drop:
    rows_to_drop.append(last_raw_index)

existing_drop_idxs = [i for i in rows_to_drop if i in df.index]
if existing_drop_idxs:
    df = df.drop(index=existing_drop_idxs, errors='ignore')

# Clean columns and rows
df = df.dropna(axis=1, how='all')
df = df.dropna(axis=0, how='all').reset_index(drop=True)

if df.shape[0] > 0:
    df.iloc[:, 0] = df.iloc[:, 0].ffill()

# remove Unnamed columns
df = df.loc[:, ~df.columns.str.contains('^Unnamed', na=False)]

out = 'tests/pcbuild_clean.csv'
df.to_csv(out, index=False)
print('Saved', out, 'shape', df.shape)
