import { useCallback, useState } from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { AuthProvider } from "./context/AuthContext";
import AdminLayout from "./layout/AdminLayout";
import ProtectedRoute from "./ProtectedRoute";
import LoginPage from "./pages/LoginPage";
import SplashIntroPage from "./pages/SplashIntroPage";
import DashboardPage from "./pages/DashboardPage";
import PatientsPage from "./pages/PatientsPage";
import AddPatientPage from "./pages/AddPatientPage";
import PatientDetailsPage from "./pages/PatientDetailsPage";
import UploadPage from "./pages/UploadPage";
import AnalysisPage from "./pages/AnalysisPage";
import ScansPage from "./pages/ScansPage";
import ReportsPage from "./pages/ReportsPage";
import AppointmentsPage from "./pages/AppointmentsPage";
import NotificationsPage from "./pages/NotificationsPage";
import ProfilePage from "./pages/ProfilePage";

const INTRO_KEY = "vc_intro_seen";

function IntroGate({ children }) {
  const [showIntro, setShowIntro] = useState(() => {
    try {
      return sessionStorage.getItem(INTRO_KEY) !== "1";
    } catch {
      return true;
    }
  });

  const finish = useCallback(() => {
    try {
      sessionStorage.setItem(INTRO_KEY, "1");
    } catch {
      /* ignore */
    }
    setShowIntro(false);
  }, []);

  if (showIntro) {
    return <SplashIntroPage onDone={finish} />;
  }
  return children;
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <IntroGate>
          <Routes>
            <Route path="/login" element={<LoginPage />} />
            <Route element={<ProtectedRoute />}>
              <Route element={<AdminLayout />}>
                <Route path="/" element={<DashboardPage />} />
                <Route path="/patients" element={<PatientsPage />} />
                <Route path="/patients/new" element={<AddPatientPage />} />
                <Route path="/patients/:id" element={<PatientDetailsPage />} />
                <Route path="/patients/:id/upload" element={<UploadPage />} />
                <Route path="/scans" element={<ScansPage />} />
                <Route path="/analysis/:scanId" element={<AnalysisPage />} />
                <Route path="/reports" element={<ReportsPage />} />
                <Route path="/appointments" element={<AppointmentsPage />} />
                <Route path="/notifications" element={<NotificationsPage />} />
                <Route path="/profile" element={<ProfilePage />} />
              </Route>
            </Route>
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </IntroGate>
      </BrowserRouter>
    </AuthProvider>
  );
}
