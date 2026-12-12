from vgsp.synthetic_demo import run_demo


def test_synthetic_demo_is_deterministic_and_verified():
    result = run_demo()
    assert result.reference_sites_retained is True
    assert abs(result.full_objective - result.reduced_objective) < 1e-12
    assert len(result.full_sites) == 3
    assert len(result.reduced_sites) == 3
    assert len(result.screened_pool) == 8
