from advent import non_negative_ints, np, nx, parse

input = parse(6, non_negative_ints)


def get_ordered_corners(G):
    """Identify two adjacent source corners with their corresponding destination corners"""
    periphery = nx.periphery(G)
    radius = nx.radius(G)
    src1 = periphery[0]
    src2 = next(
        c for c in periphery[1:] if len(nx.shortest_path(G, src1, c)) == radius + 1
    )
    periphery.remove(src1)
    periphery.remove(src2)
    dst1 = next(c for c in periphery if len(nx.shortest_path(G, src1, c)) == radius + 1)
    periphery.remove(dst1)
    dst2 = periphery[0]

    return (src1, dst1, src2, dst2)


def get_coordinates(G):
    """Find coordinates of 1, 2, 3 & 2026"""
    src1, dst1, src2, dst2 = get_ordered_corners(G)
    path1 = nx.shortest_path(G, src1, dst1)
    path2 = nx.shortest_path(G, src2, dst2)

    coords = {}

    for row, (src, dst) in enumerate(zip(path1, path2)):
        for col, id in enumerate(nx.shortest_path(G, src, dst)):
            if id in (1, 2, 3, 2026):
                coords[id] = (float(row), float(col))

    return (
        np.array(coords[1]),
        np.array(coords[2]),
        np.array(coords[3]),
        np.array(coords[2026]),
    )


def same_orientation(oi, oj, ni, nj):
    return np.sign(np.linalg.det(np.column_stack([oi, oj]))) == np.sign(
        np.linalg.det(np.column_stack([ni, nj]))
    )


G = nx.Graph()
for id, *nodes in input:
    for node in nodes:
        G.add_edge(id, node)

v1, v2, v3, v2026 = get_coordinates(G)
oi = v2 - v1  # i basis vector
oj = v3 - v1  # j basis vector
new_origin = np.array([47.0, 30.0])
ni = np.array([29.0, 59.0]) - new_origin  # New i basis vector
nj = np.array([56.0, 35.0]) - new_origin  # New j basis vector
goal = v2026 - v1  # Goal vector

if not same_orientation(oi, oj, ni, nj):
    # Different orientation, flip basis and goal vectors
    oi[0] = -oi[0]
    oj[0] = -oj[0]
    goal[0] = -goal[0]

# Compute theta and rotate
angle_deg = np.degrees(np.arccos(np.clip(np.dot(oi, ni), -1.0, 1.0)))
for i in range(round(angle_deg) // 90):
    goal[0], goal[1] = -goal[1], goal[0]  # Rotate 90 degrees

goal += new_origin  # Translate to new origin

assert nx.center(G)[0] == 397  # Part 1
assert np.array_equal(goal, np.array([27, 49]))  # Part 2
