"""Reference ONNX export metadata and shape validator."""

DEFAULT_INPUT_SHAPE = (1, 3, 224, 224)


def validate_shape(shape: tuple[int, ...]) -> bool:
    return len(shape) == 4 and shape[1] == 3 and shape[2] > 0 and shape[3] > 0
