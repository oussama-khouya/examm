
def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:


    # we loop through the whole grid
    grid = []
    for row in range(dim):
        line = ""
        for col in range(dim):
            if (row, col) in stars:
                line += "*"
            else:
                line += "."
        grid.append(line)

    return grid


print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))