type Item = { label: string; value: number; color: string };
export default function DonutChart({ items, centerLabel, centerValue }: { items: Item[]; centerLabel: string; centerValue: string | number }) {
  const total = items.reduce((a, b) => a + b.value, 0) || 1;
  let acc = 0;
  const stops = items.map(i => {
    const start = (acc / total) * 360;
    acc += i.value;
    const end = (acc / total) * 360;
    return `${i.color} ${start}deg ${end}deg`;
  }).join(', ');
  return (
    <div className="donut-wrap">
      <div className="donut" style={{ background: `conic-gradient(${stops || 'var(--border) 0 360deg'})` }}>
        <div className="donut-center"><strong>{centerValue}</strong><span>{centerLabel}</span></div>
      </div>
      <div className="legend">
        {items.map(i => (
          <div key={i.label} className="legend-item">
            <span className="legend-dot" style={{ background: i.color }} />
            <span>{i.label}</span>
            <strong>{i.value}</strong>
          </div>
        ))}
      </div>
    </div>
  );
}
