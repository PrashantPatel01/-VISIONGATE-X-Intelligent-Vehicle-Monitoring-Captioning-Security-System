export default function LogsTable({ logs }) {
  return (
    <table>
      <thead>
        <tr><th>ID</th><th>Type</th><th>Helmet</th><th>Plate</th><th>Caption</th><th>Time</th></tr>
      </thead>
      <tbody>
        {logs.map(log => (
          <tr key={log.id}>
            <td>{log.id}</td><td>{log.vehicle_type}</td><td>{log.helmet}</td>
            <td>{log.plate}</td><td>{log.caption}</td><td>{log.timestamp}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
