# Sudoku Checker
# Check that the list contains the digits '1' to '9' exactly once
def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]
# Read the 9 rows
rows = []
for r in range(9):
    row = input("Row #" + str(r + 1) + ": ")
    rows.append(row)
ok = True
# Check all rows
for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break
# Check all columns
if ok:
    for c in range(9):
        col = []
        for r in range(9):
            col.append(rows[r][c])
        if not checkset(col):
            ok = False
            break
# Check all 3x3 squares
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            square = ''
            for i in range(3):
                square += rows[r + i][c:c + 3]
            if not checkset(square):
                ok = False
# Final answer
if ok:
    print("Yes")
else:
    print("No")
