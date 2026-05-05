export default function AlertPanel({ alerts }) {
  return (
    <div className="alert-panel">
      <h3>⚠️ Live Alerts</h3>
      {alerts.map((a, i) => <p key={i}>{a}</p>)}
    </div>
  );
}
