def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    """
    Returns a list of [x1, y1, x2, y2] anchor boxes.
    """
    # Write code here
    anchors = []

    # Step 1: Calculate stride
    stride = image_size / feature_size

    # Step 2: Traverse grid row by row
    for i in range(feature_size):
        for j in range(feature_size):

            # Calculate center coordinates
            cx = (j + 0.5) * stride
            cy = (i + 0.5) * stride

            # Step 3: Generate anchors for each scale
            for s in scales:

                # Step 4: Generate anchors for each aspect ratio
                for r in aspect_ratios:

                    w = s * math.sqrt(r)
                    h = s / math.sqrt(r)

                    # Calculate box coordinates
                    x1 = cx - w / 2
                    y1 = cy - h / 2
                    x2 = cx + w / 2
                    y2 = cy + h / 2

                    anchors.append([x1, y1, x2, y2])

    return anchors
    pass