import { useEffect, useMemo, useState } from "react";
import "./App.css";

const API_URL = "https://job-feed-starter-ow40.onrender.com/jobs";
function App() {
  const [jobs, setJobs] = useState([]);
  const [city, setCity] = useState("All Cities");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchJobs() {
      try {
        const response = await fetch(API_URL);

        if (!response.ok) {
          throw new Error("Unable to load jobs");
        }

        const data = await response.json();
        setJobs(Array.isArray(data) ? data : data.jobs || []);
      } catch (err) {
        setError(
          "Could not connect to the job server. Please check your backend.",
        );
      } finally {
        setLoading(false);
      }
    }

    fetchJobs();
  }, []);

  const cities = useMemo(
    () => [
      "All Cities",
      ...new Set(jobs.map((job) => job.city).filter(Boolean)),
    ],
    [jobs],
  );

  const filteredJobs = useMemo(() => {
    return jobs.filter((job) => {
      const matchesCity =
        city === "All Cities" || job.city?.toLowerCase() === city.toLowerCase();

      const matchesSearch =
        job.title?.toLowerCase().includes(search.toLowerCase()) ||
        job.company?.toLowerCase().includes(search.toLowerCase());

      return matchesCity && matchesSearch;
    });
  }, [jobs, city, search]);

  return (
    <main className="app">
      <header className="hero">
        <div className="hero-content">
          <span className="eyebrow">YOUR CAREER STARTS HERE</span>
          <h1>Find your first opportunity.</h1>
          <p>
            Discover fresher-friendly jobs and take the next step in your
            career.
          </p>
        </div>
      </header>

      <section className="container">
        <div className="filter-panel">
          <div className="search-box">
            <span>⌕</span>
            <input
              type="search"
              placeholder="Search job title or company..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>

          <select value={city} onChange={(e) => setCity(e.target.value)}>
            {cities.map((item) => (
              <option key={item} value={item}>
                {item}
              </option>
            ))}
          </select>
        </div>

        <div className="section-heading">
          <div>
            <h2>Latest opportunities</h2>
            <p>Explore jobs suitable for freshers.</p>
          </div>
          <span className="job-count">{filteredJobs.length} jobs</span>
        </div>

        {loading && <p className="message">Loading opportunities...</p>}

        {error && <p className="message error">{error}</p>}

        {!loading && !error && filteredJobs.length === 0 && (
          <p className="message">No matching jobs found. Try another search.</p>
        )}

        <div className="job-grid">
          {filteredJobs.map((job) => (
            <article className="job-card" key={job.id}>
              <div className="card-top">
                <div className="company-icon">
                  {job.company?.charAt(0).toUpperCase() || "J"}
                </div>
                <span className="fresher-badge">Fresher friendly</span>
              </div>

              <h3>{job.title}</h3>
              <p className="company-name">{job.company}</p>

              <div className="job-meta">
                <span>📍 {job.city}</span>
                <span>💼 {job.experience}</span>
              </div>

              <div className="card-footer">
                <span className="posted-date">{job.posted_on}</span>
                <a
                  href={job.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="apply-button"
                >
                  Apply now ↗
                </a>
              </div>
            </article>
          ))}
        </div>
      </section>

      <footer>
        <p>Built to help freshers discover their next opportunity.</p>
      </footer>
    </main>
  );
}

export default App;
