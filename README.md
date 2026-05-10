# kestrel-feature-council

Constitutional council deliberation for Kestrel Sovereign.

## Installation

```bash
uv pip install kestrel-feature-council
```

The package registers `CouncilFeature` through the `kestrel_sovereign.features`
entry point group.

## Development

```bash
uv sync --extra test
uv run --extra test pytest
```
