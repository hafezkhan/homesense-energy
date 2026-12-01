"""HomeSense - Smart Home Energy Monitor."""


def get_normal_range(device):
    """Return the normal range of a device as text, e.g. '0.01,0.10'."""
    if device == 'LED Light':
        return '0.01,0.10'
    elif device == 'Television':
        return '0.05,0.50'
    elif device == 'Refrigerator':
        return '0.10,1.50'
    elif device == 'Washing Machine':
        return '0.30,2.50'
    elif device == 'Air Conditioner':
        return '0.50,5.00'
    else:
        return 'Invalid Device'


def get_energy_status(device, energy):
    """Return Normal, High, Critical, Invalid Device or Invalid Input."""
    normal_range = get_normal_range(device)

    if normal_range == 'Invalid Device':
        return 'Invalid Device'
    elif energy < 0:
        return 'Invalid Input'

    # Take the maximum from the range text
    tokens = normal_range.split(',')
    maximum_normal = float(tokens[1])

    # Up to the maximum is Normal
    if energy <= maximum_normal:
        return 'Normal'
    # Up to double the maximum is High
    elif energy <= maximum_normal * 2:
        return 'High'
    # More than double is Critical
    else:
        return 'Critical'


def needs_attention(device, energy):
    """Return True if the status is High or Critical."""
    status = get_energy_status(device, energy)
    return status == 'High' or status == 'Critical'


def calculate_cost(energy, rate):
    """Return energy times rate, or -1 if either value is negative."""
    if energy < 0:
        return -1
    elif rate < 0:
        return -1
    else:
        return energy * rate


def get_recommendation(device, energy, status):
    """Return a short recommendation for the status."""
    if status == 'Normal':
        return 'No action needed'
    elif status == 'High':
        return device + ' is using too much energy. Reduce usage soon.'
    elif status == 'Critical':
        return 'Urgent action required to reduce energy usage'
    else:
        return 'Invalid Input'


def analyze_readings(readings, rate):
    """Print the result for each reading."""
    for reading in readings.split(';'):
        tokens = reading.split(',')
        device = tokens[0]
        energy = float(tokens[1])

        status = get_energy_status(device, energy)
        attention = needs_attention(device, energy)
        cost = calculate_cost(energy, rate)
        recommendation = get_recommendation(device, energy, status)

        # -1 means no cost
        if cost >= 0:
            # Round to 2 decimal places
            cost_text = str(int(cost * 100 + 0.5) / 100)
        else:
            cost_text = 'N/A'

        print(device, '-', energy, 'kWh -', status)
        print('   Cost: AED', cost_text, '- Needs attention:', attention)
        print('   Recommendation:', recommendation)


def summarize_readings(readings, rate):
    """Return the summary of all readings as comma separated text."""
    total_readings = 0
    total_energy = 0
    total_cost = 0
    normal_count = 0
    high_count = 0
    critical_count = 0
    attention_count = 0
    # Highest reading so far
    highest_device = ''
    highest_energy = -1

    for reading in readings.split(';'):
        tokens = reading.split(',')
        device = tokens[0]
        energy = float(tokens[1])

        status = get_energy_status(device, energy)
        attention = needs_attention(device, energy)
        cost = calculate_cost(energy, rate)

        total_readings = total_readings + 1
        total_energy = total_energy + energy
        # Skip -1 costs
        if cost >= 0:
            total_cost = total_cost + cost

        if status == 'Normal':
            normal_count = normal_count + 1
        elif status == 'High':
            high_count = high_count + 1
        elif status == 'Critical':
            critical_count = critical_count + 1

        if attention:
            attention_count = attention_count + 1

        if energy > highest_energy:
            highest_energy = energy
            highest_device = device

    # Join the results with commas
    summary = str(total_readings) + ','
    summary = summary + str(total_energy) + ','
    summary = summary + str(total_cost) + ','
    summary = summary + str(normal_count) + ','
    summary = summary + str(high_count) + ','
    summary = summary + str(critical_count) + ','
    summary = summary + str(attention_count) + ','
    summary = summary + highest_device + ','
    summary = summary + str(highest_energy)
    return summary


def print_report(summary):
    """Print the final report from the summary text."""
    # Split the summary into its values
    tokens = summary.split(',')
    total_readings = int(tokens[0])
    total_energy = float(tokens[1])
    total_cost = float(tokens[2])
    normal_count = int(tokens[3])
    high_count = int(tokens[4])
    critical_count = int(tokens[5])
    attention_count = int(tokens[6])
    highest_device = tokens[7]
    highest_energy = float(tokens[8])

    print('========== HomeSense Report ==========')
    print('Readings analyzed:', total_readings)
    print('Normal:', normal_count)
    print('High:', high_count)
    print('Critical:', critical_count)
    print('Readings requiring attention:', attention_count)
    # Round to 2 decimal places
    print('Total energy:', int(total_energy * 100 + 0.5) / 100, 'kWh')
    print('Estimated cost: AED', int(total_cost * 100 + 0.5) / 100)
    print('Highest consumption:', highest_device, '-', int(highest_energy * 100 + 0.5) / 100, 'kWh')


def run_boundary_tests():
    """Print PASS or FAIL for each boundary test."""
    # Each test is 'device,energy,expected,description'
    tests = 'LED Light,0.01,Normal,Exactly at lower normal limit;'
    tests = tests + 'Television,0.50,Normal,Exactly at upper normal limit;'
    tests = tests + 'Refrigerator,1.51,High,Slightly above normal range;'
    tests = tests + 'Washing Machine,8.00,Critical,Significantly above normal range;'
    tests = tests + 'Air Conditioner,0,Normal,Zero energy consumption;'
    tests = tests + 'Refrigerator,-1.0,Invalid Input,Negative energy consumption;'
    tests = tests + 'Smartphone,1.0,Invalid Device,Unknown device'

    print('========== Boundary Tests ==========')
    for test in tests.split(';'):
        tokens = test.split(',')
        device = tokens[0]
        energy = float(tokens[1])
        expected = tokens[2]
        description = tokens[3]

        status = get_energy_status(device, energy)

        if status == expected:
            result = 'PASS'
        else:
            result = 'FAIL'

        print(result, '-', description, '-', device, energy, '->', status)


def main():
    """Run the program."""
    readings = 'LED Light,0.06;'
    readings = readings + 'LED Light,0.18;'
    readings = readings + 'Television,0.32;'
    readings = readings + 'Television,1.20;'
    readings = readings + 'Refrigerator,0.80;'
    readings = readings + 'Refrigerator,2.20;'
    readings = readings + 'Washing Machine,1.40;'
    readings = readings + 'Washing Machine,4.50;'
    readings = readings + 'Air Conditioner,2.80;'
    readings = readings + 'Air Conditioner,7.50'
    # Cost per kWh in AED
    rate = 0.30

    analyze_readings(readings, rate)
    summary = summarize_readings(readings, rate)
    print_report(summary)
    print('')
    run_boundary_tests()


if __name__ == '__main__':
    main()
