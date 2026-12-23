import { useAuth } from "../context/AuthContext";

export default function ProfilePage() {
  const { user } = useAuth();
  return (
    <div>
      <h2>Profile</h2>
      <div className="card">
        <p><strong>Name:</strong> {user?.full_name}</p>
        <p><strong>Email:</strong> {user?.email}</p>
        <p><strong>Role:</strong> {user?.role}</p>
        <p className="muted">Administrator access to screening, reports and clinic operations.</p>
      </div>
    </div>
  );
}
