# app/lca_engine.py

import pandas as pd

class LCAEngine:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def calculate(self):
        results = {
            "total_co2": self.df["CO2_Emissions_kg"].sum() if "CO2_Emissions_kg" in self.df else 0,
            "total_sox": self.df["SOx_Emissions_kg"].sum() if "SOx_Emissions_kg" in self.df else 0,
            "total_nox": self.df["NOx_Emissions_kg"].sum() if "NOx_Emissions_kg" in self.df else 0,
            "total_energy": self.df["Energy_Consumption_kWh"].sum() if "Energy_Consumption_kWh" in self.df else 0,
            "total_water": self.df["Water_Consumption_L"].sum() if "Water_Consumption_L" in self.df else 0,
            "total_waste_slag": self.df["Waste_Slag_kg"].sum() if "Waste_Slag_kg" in self.df else 0,
            "avg_scrap_content": self.df["Scrap_Content_%"].mean() if "Scrap_Content_%" in self.df else 0,
            "avg_recycling_rate": self.df["Recycling_Rate_%"].mean() if "Recycling_Rate_%" in self.df else 0,
            "avg_ore_grade": self.df["Ore_Grade_%"].mean() if "Ore_Grade_%" in self.df else 0,
            "total_production_volume": self.df["Production_Volume_tons"].sum() if "Production_Volume_tons" in self.df else 0,
        }

        # Example score
        results["lca_score"] = (
            results["total_co2"] * 0.4
            + results["total_energy"] * 0.3
            + results["total_water"] * 0.2
            + results["total_waste_slag"] * 0.1
        )
        return results


import pandas as pd

def prepare_records(df: pd.DataFrame, chunk_size: int = 100):
    """
    Split dataset into smaller chunks (DataFrames) for pagination.
    """
    records = []
    for start in range(0, len(df), chunk_size):
        end = min(start + chunk_size, len(df))
        chunk_df = df.iloc[start:end].reset_index(drop=True)
        records.append(chunk_df)  # append DataFrame, not string
    return records


