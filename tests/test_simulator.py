from src.sensors.simulate_sensors import generate_sample

def test_generate_sample():
    s = generate_sample()
    assert 'temperature_c' in s
    assert 'timestamp' in s
