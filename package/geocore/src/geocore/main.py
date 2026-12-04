import argparse

from geocore.config import DATA_DIR
from geocore.database import Base, engine
from geocore.seed_geojson import (
    insert_campus_buildings,
    insert_campus_locations,
    insert_parking_areas,
    insert_rooms,
)
from geocore.services.building_rooms import get_building_rooms


def seed():
    Base.metadata.create_all(engine)

    insert_campus_locations(
        f"{DATA_DIR}/geojson/boundary/mbt_campus.geojson"
    )
    insert_campus_buildings(
        f"{DATA_DIR}/geojson/buildings/mbt_buildings_outline.geojson"
    )
    insert_parking_areas(
        f"{DATA_DIR}/geojson/transport/mbt_parking_areas_outline.geojson"
    )

    insert_rooms(
        f"{DATA_DIR}/geojson/rooms/mbt_main_building_f0_outline.geojson"
    )
    insert_rooms(
        f"{DATA_DIR}/geojson/rooms/mbt_main_building_f1_outline.geojson"
    )


def cli():
    parser = argparse.ArgumentParser(
        prog="geocore",
        description="Geocore management CLI",
    )

    parser.add_argument(
        "--seed",
        action="store_true",
        help="Seed geospatial data into the database",
    )

    args = parser.parse_args()

    if args.seed:
        seed()
    else:
        parser.print_help()


if __name__ == "__main__":
    cli()
