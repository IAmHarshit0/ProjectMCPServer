import os
import pickle

# Load model and encoders once
base_path = os.path.dirname(__file__)

model_path = os.path.join(base_path, "Pickle", "model.pkl")
encoder_path = os.path.join(base_path, "Pickle", "encode.pkl")

model = pickle.load(open(model_path, "rb"))
encoders = pickle.load(open(encoder_path, "rb"))


def forecast_sales(
    item_weight,
    item_visibility,
    item_type,
    outlet_location_type,
    outlet_identifier,
    item_fat_content,
    item_mrp,
    outlet_size,
    outlet_type,
    outlet_years
):
    """
    Predict sales for a product.
    """

    user_input = {
        "New_Item_Type": item_type,
        "Outlet_Location_Type": outlet_location_type,
        "Item_Fat_Content": item_fat_content,
        "Outlet_Size": outlet_size,
        "Outlet_Type": outlet_type,
        "Outlet_Identifier": outlet_identifier
    }

    encoded_values = []

    for column, value in user_input.items():

        encoder = encoders[column]

        if value not in encoder.classes_:
            raise ValueError(
                f"'{value}' not found in encoder for '{column}'"
            )

        encoded_values.append(
            encoder.transform([value])[0]
        )

    final_input = [[
        item_weight,
        encoded_values[2],  # Item_Fat_Content
        item_visibility,
        item_mrp,
        encoded_values[3],  # Outlet_Size
        encoded_values[1],  # Outlet_Location_Type
        encoded_values[4],  # Outlet_Type
        encoded_values[0],  # New_Item_Type
        outlet_years,
        encoded_values[5]   # Outlet_Identifier
    ]]

    prediction = model.predict(final_input)[0]

    return float(prediction)