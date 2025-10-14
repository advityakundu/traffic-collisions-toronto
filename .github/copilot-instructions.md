# Copilot Instructions for AI Coding Agents

## Project Overview
This codebase analyzes Toronto traffic collision data using Python scripts and geospatial files. It is primarily a data analysis project focused on CSV, GeoJSON, and GPKG formats.

## Key Files
- `traffic_analysis.py`: Main analysis script. Reads, processes, and visualizes traffic collision data.
- Data files: Multiple CSVs and geospatial files (GeoJSON, GPKG) with different projections and schemas.

## Data Flow
- Data is loaded from CSV/GeoJSON/GPKG files.
- Analysis and visualization are performed in `traffic_analysis.py`.
- Outputs may include plots (e.g., `Figure_1.png`) and processed data files.

## Patterns & Conventions
- Use pandas and geopandas for data manipulation.
- Visualizations are typically saved as PNG files in the root directory.
- Data files are versioned by projection (e.g., `2952`, `4326`).
- Scripts expect files to be present in the root directory; avoid moving or renaming data files without updating code.

## Developer Workflows
- Run analysis by executing `traffic_analysis.py`.
- No build system or test suite detected; focus is on exploratory analysis.
- Debug by inspecting intermediate DataFrames and visual outputs.
- Add new data files in the same format and update scripts to process them.

## Integration Points
- External dependencies: pandas, geopandas, matplotlib (install via pip if missing).
- No API or service integration; all processing is local and file-based.

## Example Usage
```python
import pandas as pd
df = pd.read_csv('traffic-collisions-4326.csv')
# ...existing code...
```

## Recommendations for AI Agents
- Prioritize code that loads, processes, and visualizes data from the provided files.
- When adding new analysis, follow the structure in `traffic_analysis.py`.
- Document any new data sources or output files clearly in comments.
- If adding dependencies, ensure they are pip-installable and note them in instructions.

---

If any section is unclear or missing, please provide feedback to improve these instructions.