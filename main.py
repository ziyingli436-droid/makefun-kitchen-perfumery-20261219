import os

ENTRY = (
    "100 ml inspired-by Black Opium (not affiliated). Mix 20.0 g concentrate with 80.0 g perfumer's alcohol. "
    "Concentrate: coffee CO2 extract 4.0 g, vanillin 3.0 g, ethyl vanillin 1.0 g, patchouli oil 2.0 g, "
    "jasmine absolute 10% dilution 3.0 g, orange blossom absolute 10% dilution 2.0 g, pink pepper oil 0.6 g, "
    "pear accord 1.4 g, cedarwood oil 1.0 g, benzoin resinoid 50% 1.0 g, ambroxan 10% dilution 1.0 g. "
    "Steps: weigh into glass; warm gently in a water bath until vanillin dissolves; add alcohol and shake; "
    "macerate 4 weeks in the dark, shaking daily in week 1; chill 48 hours, coffee-filter, rest 1 week, bottle. "
    "Patch test diluted on inner elbow for 24 hours. Avoid broken skin and eyes; keep away from flame; personal use only."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(ENTRY)

if __name__ == '__main__':
    main()
