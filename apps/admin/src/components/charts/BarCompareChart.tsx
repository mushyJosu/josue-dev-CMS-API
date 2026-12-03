type Item = { label: string; value: number; color: string };
export default function BarCompareChart({ items }: { items: Item[] }) {
  const max = Math.max(1, ...items.map(i => i.value));
  return (
    <div className="chart-bars">
      {items.map(i => (
        <div key={i.label} className="chart-bar-row">
          <div className="chart-bar-label" title={i.label}>{i.label}</div>
          <div className="chart-bar-track"><div className="chart-bar-fill" style={{ width: `${(i.value / max) * 100}%`, background: i.color }} /></div>
          <div className="chart-bar-val">{i.value.toLocaleString()}</div>
        </div>
      ))}
    </div>
  );
}
