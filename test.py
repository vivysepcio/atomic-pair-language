from Atom import Atom
from Pair import Pair
from Value import Value

def test_parser():
    atom = Value.parse("45")
    assert isinstance(atom, Atom), "Expected an Atom object"
    assert atom.sum() == 45, "Incorrect sum value"
    assert atom.max() == 45, "Incorrect max value"
    assert atom.min() == 45, "Incorrect min value"
    assert atom.lenght() == 1, "Incorrect length value"
    assert atom.average() == 45, "Incorrect average value"
    assert atom.max_dev_average(atom.average()) == 0.0, "Incorrect max dev average value"
    assert atom.min_dev_average(atom.average()) == 0.0, "Incorrect min dev average value"
    print(atom)

    atom = Value.parse("(((25)))")
    assert isinstance(atom, Atom), "Expected an Atom object"
    assert atom.sum() == 25, "Incorrect sum value"
    assert atom.max() == 25, "Incorrect max value"
    assert atom.min() == 25, "Incorrect min value"
    assert atom.lenght() == 1, "Incorrect length value"
    assert atom.average() == 25, "Incorrect average value"
    assert atom.max_dev_average(atom.average()) == 0.0, "Incorrect max dev average value"
    assert atom.min_dev_average(atom.average()) == 0.0, "Incorrect min dev average value"
    print(atom)

    pair = Value.parse("(1, 3)")
    assert isinstance(pair, Pair), "Expected a Pair object"
    assert pair.sum() == 4, "Incorrect sum value"
    assert pair.max() == 3, "Incorrect max value"
    assert pair.min() == 1, "Incorrect min value"
    assert pair.lenght() == 2, "Incorrect length value"
    assert pair.average() == 4 / 2, "Incorrect average value"
    assert pair.max_dev_average(pair.average()) == 1.0, "Incorrect max dev average value"
    assert pair.min_dev_average(pair.average()) == 1.0, "Incorrect min dev average value"
    print(pair)

    nested_pair = Value.parse("((1, 3), (4, 5))")
    assert isinstance(nested_pair, Pair), "Expected a Pair object"
    assert nested_pair.sum() == 13, "Incorrect sum value"
    assert nested_pair.max() == 5, "Incorrect max value"
    assert nested_pair.min() == 1, "Incorrect min value"
    assert nested_pair.lenght() == 4, "Incorrect length value"
    assert nested_pair.average() == 13 / 4, "Incorrect average value"
    assert nested_pair.max_dev_average(nested_pair.average()) == 2.25, "Incorrect max dev average value"
    assert nested_pair.min_dev_average(nested_pair.average()) == 0.25, "Incorrect min dev average value"
    print(nested_pair)

    complex_structure = Value.parse("(((1, 4), (2, 3)))")
    assert isinstance(complex_structure, Pair), "Expected a Pair object"
    assert complex_structure.sum() == 10, "Incorrect sum value"
    assert complex_structure.max() == 4, "Incorrect max value"
    assert complex_structure.min() == 1, "Incorrect min value"
    assert complex_structure.lenght() == 4, "Incorrect length value"
    assert complex_structure.average() == 10 / 4, "Incorrect average value"
    assert complex_structure.max_dev_average(complex_structure.average()) == 1.5, "Incorrect max dev average value"
    assert complex_structure.min_dev_average(complex_structure.average()) == 0.5, "Incorrect min dev average value"
    print(complex_structure)

    complex_structure = Value.parse("((1, (3, 5)), (4, (345, 23)))")
    assert isinstance(complex_structure, Pair), "Expected a Pair object"
    assert complex_structure.sum() == 381, "Incorrect sum value"
    assert complex_structure.max() == 345, "Incorrect max value"
    assert complex_structure.min() == 1, "Incorrect min value"
    assert complex_structure.lenght() == 6, "Incorrect length value"
    assert complex_structure.average() == 381 / 6, "Incorrect average value"
    assert complex_structure.max_dev_average(complex_structure.average()) == 281.5, "Incorrect max dev average value"
    assert complex_structure.min_dev_average(complex_structure.average()) == 40.5, "Incorrect min dev average value"
    print(complex_structure)

    print("All tests passed successfully!")

test_parser()
