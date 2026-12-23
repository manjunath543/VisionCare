/** Append JWT so <img src> can load authenticated media. */
export function mediaUrl(path) {
  if (!path) return "";
  if (path.startsWith("blob:") || path.startsWith("data:")) return path;
  const token = localStorage.getItem("vc_token");
  if (!token) return path;
  const join = path.includes("?") ? "&" : "?";
  return `${path}${join}access_token=${encodeURIComponent(token)}`;
}
