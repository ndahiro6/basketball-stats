interface Props {
  brandName: string;
}

const NavBar = ({ brandName }: Props) => {
  return (
    <nav className="navbar navbar-expand-lg bg-body-tertiary">
      <div className="container-fluid">
        <a className="navbar-brand" href="#">
          <span
            className="text-primary"
            style={{ color: "dark blue", fontWeight: "bold" }}
          >
            {brandName}
          </span>
        </a>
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
              <a className="nav-link" href="#">
                LeBron James
              </a>
            </li>
            <li className="nav-item">
              <a className="nav-link" href="#">
                Caitlin Clark
              </a>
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
