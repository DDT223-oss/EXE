def subckt_rlc(name: str, r: float, l: float, c: float) -> str:
    return f'.SUBCKT {name} 1 2\nR1 1 3 {r}\nL1 3 4 {l}\nC1 4 2 {c}\n.ENDS\n'
