def generate(numRows: int) -> list[list[int]]:
    ans: list[list[int]] = []

    for row_idx in range(numRows):
        row = [1]

        if row_idx > 0:
            prev = ans[-1]
            for col_idx in range(1, row_idx):
                row.append(prev[col_idx - 1] + prev[col_idx])

            row.append(1)

        ans.append(row)

    return ans

numRows = 5
print(generate(numRows))
