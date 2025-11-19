def pick_peaks(arr):
    result = {
        "pos": [],
        "peaks": []
    }

    pos_platue = None

    for n in range(1, len(arr) - 1):
        if arr[n] > arr[n - 1]:
            pos_platue = n
        
        elif arr[n] < arr[n - 1] and pos_platue is not None:
            result["pos"].append(pos_platue)
            result["peaks"].append(arr[pos_platue])
            pos_platue = None

    if pos_platue is not None and arr[-1] < arr[pos_platue]:
        result["pos"].append(pos_platue)
        result["peaks"].append(arr[pos_platue])

    return result
