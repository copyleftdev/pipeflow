from pipeflow import load_config


def test_config_with_sources_runs():
    config = {
        "sources": [
            {"name": "users", "records": [{"id": 1}, {"id": 2}]},
            {"name": "orders", "records": [{"id": 9}]},
        ]
    }
    pipeline = load_config(config)

    assert not pipeline.is_noop
    assert pipeline.run() == [{"id": 1}, {"id": 2}, {"id": 9}]


def test_source_without_records_yields_nothing():
    config = {"sources": [{"name": "empty_source"}]}
    pipeline = load_config(config)

    assert not pipeline.is_noop
    assert pipeline.run() == []
