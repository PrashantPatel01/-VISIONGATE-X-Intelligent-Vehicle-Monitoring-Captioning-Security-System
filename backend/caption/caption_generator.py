def generate_caption(result, plate):
    if result['type'] == "motorcycle" and result['helmet'] == "No":
        return f"Bike without helmet {plate}"
    elif result['type'] == "car":
        return f"Car detected {plate}"
    else:
        return f"{result['type']} {plate}"
