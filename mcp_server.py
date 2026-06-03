from mcp.server.fastmcp import FastMCP 
from Utils.utilHD import predict_heart_disease
from Utils.utilOC import estimated_price, load_saved_artifacts
from Utils.utilSF import forecast_sales

load_saved_artifacts()

mcp = FastMCP("Portfolio_ML_Server")

@mcp.tool()
async def predict_heart_disease_tool(
    age: int,
    blood_pressure: float,
    cholesterol: float,
    bmi: float,
    sleep_hours: int,
    triglyceride: float,
    blood_sugar: float,
    crp: float,
    homocysteine: float,
    gender: str,
    exercise_habits: str
):
    """Predict the likelihood of heart disease based on patient features."""
    return predict_heart_disease(
        age,
        blood_pressure,
        cholesterol,
        bmi,
        sleep_hours,
        triglyceride,
        blood_sugar,
        crp,
        homocysteine,
        gender,
        exercise_habits
    )

@mcp.tool()
async def forecast_sales_tool(
    item_weight: float,
    item_visibility: float,
    item_type: str,
    outlet_location_type: str,
    outlet_identifier: str,
    item_fat_content: str,
    item_mrp: float,
    outlet_size: str,
    outlet_type: str,
    outlet_years: int
):
    """Predict sales for a product."""
    return forecast_sales(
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
    )

@mcp.tool()
async def estimated_price_tool(
    brand: str,
    fuel: str,
    transmission: str,
    owner: str,
    seller: str,
    year: int,
    km: int,
    mileage: int,
    engine_cc: int,
    max_bhp: int,
    seats: int
):
    """Predict sales for a product."""
    return estimated_price(
        brand,
        fuel,
        transmission,
        owner,
        seller,
        year,
        km,
        mileage,
        engine_cc,
        max_bhp,
        seats
    )

if __name__ == "__main__":
    mcp.run()
