import { Link } from "react-router-dom";

interface Props {
  brandName: string;
  player1: string;
  player2: string;
}

const NavBar = ({ brandName, player1, player2 }: Props) => {
  return (
    <nav className="navbar navbar-expand-lg bg-body-tertiary">
      <div className="container-fluid">
        <Link className="navbar-brand" to="/">
          <span
            className="text-primary"
            style={{ color: "dark blue", fontWeight: "bold" }}
          >
            {brandName}
          </span>
        </Link>
        <button
          className="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#navbarNav"
          aria-controls="navbarNav"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span className="navbar-toggler-icon"></span>
        </button>
        <div className="collapse navbar-collapse" id="navbarNav">
          {/* Main navigation items on the left */}
          <ul className="navbar-nav me-auto mb-2 mb-lg-0">
            <li className="nav-item">
              <Link className="nav-link" to={`/${player1}`}>
                {player1}
              </Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link" to={`/${player2}`}>
                {player2}
              </Link>
            </li>
          </ul>

          {/* Dropdown moved to the right corner with extra spacing */}
          <ul className="navbar-nav ms-auto">
            <li className="nav-item dropdown me-3">
              <a
                className="nav-link dropdown-toggle"
                href="#"
                role="button"
                data-bs-toggle="dropdown"
                aria-expanded="false"
              >
                More info
              </a>
              <ul className="dropdown-menu">
                <li>
                  <a className="dropdown-item" href="#">
                    About Stella
                  </a>
                </li>
                <li>
                  <a className="dropdown-item" href="#">
                    Contact Stella
                  </a>
                </li>
              </ul>
            </li>
          </ul>
        </div>
      </div>
    </nav>
  );
};

export default NavBar;
