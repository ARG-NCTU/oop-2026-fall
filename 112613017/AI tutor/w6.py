def sequenceCheck(playlist, requested) -> bool:
    pi, ri = 0, 0
    if len(requested) > len(playlist):
        return False
    while pi < len(playlist) and ri < len(requested):
        if playlist[pi] == requested[ri]:
            pi += 1
            ri += 1
        else:
            pi += 1
    return ri == len(requested)