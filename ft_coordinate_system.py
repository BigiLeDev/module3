import math


def create_point(text: str) -> tuple:
    valid = True
    try:
        coords = text.split(',')
        point_x = int(coords[0])
        point_y = int(coords[1])
        point_z = int(coords[2])
        point = tuple([point_x, point_y, point_z])
        print(f"Parsed position: {point}")
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: {e.args}")
        valid = False
    if valid:
        return point


def show_distance(point1: tuple, point2: tuple) -> None:
    if point2:
        distance = math.sqrt((point1[0] - point2[0])**2 +
                             (point1[1] - point2[1])**2 +
                             (point1[2] - point2[2])**2)
        print(f"Distance between {point1} and {point2}: {distance:.2f}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    point1 = tuple([0, 0, 0])
    point = tuple([10, 20, 5])
    print(f"Position created: {point}")
    show_distance(point1, point)
    pos = "3,4,0"
    print(f"\nParsing coordinates \"{pos}\"")
    new_point = create_point(pos)
    if new_point:
        point = new_point
        show_distance(point1, point)
    pos = "abc,def,ghi"
    print(f"\nParsing coordinates \"{pos}\"")
    new_point = create_point(pos)
    if new_point:
        point = new_point
        show_distance(point1, point)
    print("\nUnpacking demonstration:")
    x, y, z = point
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")
