from dataclasses import dataclass

@dataclass
class DataRecord:
    process: str
    material: str

    # Environmental Impacts
    co2_emissions_kg: float = 0.0
    sox_emissions_kg: float = 0.0
    nox_emissions_kg: float = 0.0

    # Resource & Process Metrics
    energy_consumption_kwh: float = 0.0
    water_consumption_liters: float = 0.0
    waste_slag_quantity: float = 0.0

    # Material Efficiency Metrics
    scrap_content_percentage: float = 0.0
    recycling_rate_percentage: float = 0.0
    ore_grade: float = 0.0

    # Output Metric
    production_volume: float = 0.0
