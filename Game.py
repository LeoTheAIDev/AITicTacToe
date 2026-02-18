table1 = [" │ │ "]
table2 = ["─────"]
table3 = [" │ │ "]
table4 = ["─────"]
table5 = [" │ │ "]

print(table1)
print(table2)
print(table3)
print(table4)
print(table5)

top = {}
middle = {}
bottom = {}

end = False
xTurn = False   # X starts (because we enter while xTurn == False)
oTurn = True

while end == False:

    # ---------------- X TURN ----------------
    while xTurn == False and end == False:
        mark = "X"

        try:
            x = int(input("Enter the x value: ").strip())
            y = int(input("Enter y value: ").strip())
        except ValueError:
            continue

        if x > 3 or y > 3 or x < 1 or y < 1:
            continue

        placed = False

        if x == 1 and y == 1:
            if bottom.get("left") == "X" or bottom.get("left") == "O":
                continue
            else:
                bottom["left"] = mark
                placed = True

        elif x == 2 and y == 1:
            if bottom.get("center") == "X" or bottom.get("center") == "O":
                continue
            else:
                bottom["center"] = mark
                placed = True

        elif x == 3 and y == 1:
            if bottom.get("right") == "X" or bottom.get("right") == "O":
                continue
            else:
                bottom["right"] = mark
                placed = True

        elif x == 1 and y == 2:
            if middle.get("left") == "X" or middle.get("left") == "O":
                continue
            else:
                middle["left"] = mark
                placed = True

        elif x == 2 and y == 2:
            if middle.get("center") == "X" or middle.get("center") == "O":
                continue
            else:
                middle["center"] = mark
                placed = True

        elif x == 3 and y == 2:
            if middle.get("right") == "X" or middle.get("right") == "O":
                continue
            else:
                middle["right"] = mark
                placed = True

        elif x == 1 and y == 3:
            if top.get("left") == "X" or top.get("left") == "O":
                continue
            else:
                top["left"] = mark
                placed = True

        elif x == 2 and y == 3:
            if top.get("center") == "X" or top.get("center") == "O":
                continue
            else:
                top["center"] = mark
                placed = True

        elif x == 3 and y == 3:
            if top.get("right") == "X" or top.get("right") == "O":
                continue
            else:
                top["right"] = mark
                placed = True

        if placed == True:
            if y == 3:
                row = table1
            elif y == 2:
                row = table3
            else:
                row = table5

            if x == 1:
                row[0] = mark + row[0][1:]
            elif x == 2:
                row[0] = row[0][:2] + mark + row[0][3:]
            elif x == 3:
                row[0] = row[0][:4] + mark + row[0][5:]

            print(table1)
            print(table2)
            print(table3)
            print(table4)
            print(table5)

            c11 = bottom.get("left", " ")
            c21 = bottom.get("center", " ")
            c31 = bottom.get("right", " ")
            c12 = middle.get("left", " ")
            c22 = middle.get("center", " ")
            c32 = middle.get("right", " ")
            c13 = top.get("left", " ")
            c23 = top.get("center", " ")
            c33 = top.get("right", " ")

            if (c11 == c21 == c31 != " ") or (c12 == c22 == c32 != " ") or (c13 == c23 == c33 != " ") or \
               (c11 == c12 == c13 != " ") or (c21 == c22 == c23 != " ") or (c31 == c32 == c33 != " ") or \
               (c11 == c22 == c33 != " ") or (c31 == c22 == c13 != " "):
                print("X wins!")
                end = True
                break

            if (c11 != " " and c21 != " " and c31 != " " and
                c12 != " " and c22 != " " and c32 != " " and
                c13 != " " and c23 != " " and c33 != " "):
                print("Tie!")
                end = True
                break

            xTurn = True
            oTurn = False

    # ---------------- O TURN ----------------
    while oTurn == False and end == False:
        mark = "O"

        try:
            x = int(input("Enter the x value: ").strip())
            y = int(input("Enter y value: ").strip())
        except ValueError:
            continue

        if x > 3 or y > 3 or x < 1 or y < 1:
            continue

        placed = False

        if x == 1 and y == 1:
            if bottom.get("left") == "X" or bottom.get("left") == "O":
                continue
            else:
                bottom["left"] = mark
                placed = True

        elif x == 2 and y == 1:
            if bottom.get("center") == "X" or bottom.get("center") == "O":
                continue
            else:
                bottom["center"] = mark
                placed = True

        elif x == 3 and y == 1:
            if bottom.get("right") == "X" or bottom.get("right") == "O":
                continue
            else:
                bottom["right"] = mark
                placed = True

        elif x == 1 and y == 2:
            if middle.get("left") == "X" or middle.get("left") == "O":
                continue
            else:
                middle["left"] = mark
                placed = True

        elif x == 2 and y == 2:
            if middle.get("center") == "X" or middle.get("center") == "O":
                continue
            else:
                middle["center"] = mark
                placed = True

        elif x == 3 and y == 2:
            if middle.get("right") == "X" or middle.get("right") == "O":
                continue
            else:
                middle["right"] = mark
                placed = True

        elif x == 1 and y == 3:
            if top.get("left") == "X" or top.get("left") == "O":
                continue
            else:
                top["left"] = mark
                placed = True

        elif x == 2 and y == 3:
            if top.get("center") == "X" or top.get("center") == "O":
                continue
            else:
                top["center"] = mark
                placed = True

        elif x == 3 and y == 3:
            if top.get("right") == "X" or top.get("right") == "O":
                continue
            else:
                top["right"] = mark
                placed = True

        if placed == True:
            if y == 3:
                row = table1
            elif y == 2:
                row = table3
            else:
                row = table5

            if x == 1:
                row[0] = mark + row[0][1:]
            elif x == 2:
                row[0] = row[0][:2] + mark + row[0][3:]
            elif x == 3:
                row[0] = row[0][:4] + mark + row[0][5:]

            print(table1)
            print(table2)
            print(table3)
            print(table4)
            print(table5)

            c11 = bottom.get("left", " ")
            c21 = bottom.get("center", " ")
            c31 = bottom.get("right", " ")
            c12 = middle.get("left", " ")
            c22 = middle.get("center", " ")
            c32 = middle.get("right", " ")
            c13 = top.get("left", " ")
            c23 = top.get("center", " ")
            c33 = top.get("right", " ")

            if (c11 == c21 == c31 != " ") or (c12 == c22 == c32 != " ") or (c13 == c23 == c33 != " ") or \
               (c11 == c12 == c13 != " ") or (c21 == c22 == c23 != " ") or (c31 == c32 == c33 != " ") or \
               (c11 == c22 == c33 != " ") or (c31 == c22 == c13 != " "):
                print("O wins!")
                end = True
                break

            if (c11 != " " and c21 != " " and c31 != " " and
                c12 != " " and c22 != " " and c32 != " " and
                c13 != " " and c23 != " " and c33 != " "):
                print("Tie!")
                end = True
                break

            oTurn = True
            xTurn = False
            
