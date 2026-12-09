def test_market_intel_package_imports() -> None:
    """Verify that the src-layout package can be imported."""
    import market_intel

    assert market_intel is not None
