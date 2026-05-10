"""Contracts for shared council-session cost estimation."""

from kestrel_feature_council.costing import calculate_estimated_cost


def test_calculate_estimated_cost_uses_provider_level_defaults():
    cost = calculate_estimated_cost("vertex_ai", 1_000_000, 1_000_000)
    assert cost == 6.25


def test_calculate_estimated_cost_falls_back_to_openai_for_unknown_provider():
    cost = calculate_estimated_cost("unknown", 1_000_000, 1_000_000)
    assert cost == 20.0
