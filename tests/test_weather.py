"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest
from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)

@pytest.mark.parametrize("time, erwartet",[("02:01",121), ("2:01",121), ("02:1",121), 
                                           ("2:1",121), ("23:59",1439), ("12:59",779)
                          ])
def test_prase_time(time, erwartet):
    assert parse_time(time)==erwartet

def test_parse_time_errors():
    with pytest.raises(ValueError):
        parse_time("12:60")
        with pytest.raises(ValueError):
            parse_time('24:00')
def test_parse_time_regular_time():
    assert parse_time("14:21") == 861
    with pytest.raises(ValueError):
        parse_time("24:01")
    with pytest.raises(ValueError):
        parse_time("23:61")
    with pytest.raises(ValueError):
        parse_time("23/11")
    with pytest.raises(ValueError):
        parse_time("-19:14")
    with pytest.raises(ValueError):
        parse_time("12:30:00")
@pytest.mark.parametrize('line',[(["Köln", "12:00", 22.9]), (""), ('Köln;14:21;21.7;chundra'), (';14:21;21.7'), 
                                 ('Köln;14:60;21.7'), (' Köln ; 14:21 , 21.7')
                                ])
def test_parse_measurment_regular_line(line):
    with pytest.raises(ValueError):
        parse_measurement(line)
def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)
    assert parse_measurement(' Köln ; 14:21 ; 21.7')
    assert parse_measurement(' Köln ; 14:21 ; 21')
 

    


def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]
    assert filter_by_temperature(measurements, 18.5, 18.5) == [
        ("Düsseldorf", 720, 18.5)
    ]
    with pytest.raises(ValueError): 
        filter_by_temperature(measurements,  20, 15)
    result = filter_by_temperature(measurements, 10, 12)
    result is not measurements
    
    original = measurements.copy()
    result2 = filter_by_temperature(measurements, 13, 14)
    original == result2
    


def test_random():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]
    assert filter_by_temperature(measurements, 2, 12 ) != [
        ("Düsseldorf", 720, 18.5)
    ]
    
    
    
def filter_by_temperature_dublicate():
    measurements = [
              ("Köln", 600, 10.0),
              ("Düsseldorf", 720, 18.5),
              ("Bonn", 900, 25.0)
    ] 
    assert filter_by_temperature(measurements, 15, 20) == [("Köln", 600, 10.0), ("Bonn", 900, 25.0)]    
    
    

def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0
    with pytest.raises(ValueError):
        average_temperature(measurements, 'köln')
    



def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)
