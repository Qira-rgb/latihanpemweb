export const metadata = { title: "Ringkas Pengumuman - 124140155" };

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body style={{ fontFamily: "system-ui, sans-serif", maxWidth: 720, margin: "2rem auto", padding: "0 1rem" }}>
        {children}
      </body>
    </html>
  );
}
