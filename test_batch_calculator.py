from batch_calculator import process_calculation

def test_process_calculation():
    #add
    assert process_calculation("add", "10", "5") == ("OK", 15, "")
    #sub
    assert process_calculation("subtract", "10", "5") == ("OK", 5, "")
    #mult
    assert process_calculation("multiply", "10", "5") == ("OK", 50, "")
    #div
    assert process_calculation("divide", "10", "5") == ("OK", 2, "")
    #negatives
    assert process_calculation("add", "-10", "5") == ("OK", -5, "")
    #decimals
    assert process_calculation("subtract", "4.5", "2.3") == ("OK", 2.2, "")
    #whitespace
    assert process_calculation(" add    ", " 10 ", " 5 ") == ("OK", 15, "")
    #unknown operation
    assert process_calculation("power", "10", "2") == ("ERROR", "", "UNKNOWN_OPERATION")
    #invalid number
    assert process_calculation("add", "ten", "five") == ("ERROR", "", "INVALID_NUMBER")
    #division by zero 
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
    ##error priority
    #unknown operation with invalid number should return UNKNOWN_OPERATION
    assert process_calculation("power", "10", "two") == ("ERROR", "", "UNKNOWN_OPERATION")
    #invalid number with zero divisor
    assert process_calculation("divide", "ten", "0") == ("ERROR", "", "INVALID_NUMBER")
    #empty operand
    assert process_calculation("add", "10", " ") == ("ERROR", "", "INVALID_NUMBER")
