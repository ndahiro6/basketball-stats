function Home() {
  return (
    <div className="container mt-4">
      <div className="jumbotron bg-light p-5 rounded">
        <h1 className="display-4">Welcome to Basketball Stats</h1>
        <p className="lead">
          Your ultimate destination for basketball player statistics and information.
        </p>
        <hr className="my-4" />
        <p>
          Explore detailed stats, career highlights, and information about your favorite players.
        </p>
        <div className="row mt-4">
          <div className="col-md-6">
            <div className="card">
              <div className="card-body">
                <h5 className="card-title">NBA Stars</h5>
                <p className="card-text">Check out stats from current and legendary NBA players.</p>
              </div>
            </div>
          </div>
          <div className="col-md-6">
            <div className="card">
              <div className="card-body">
                <h5 className="card-title">WNBA Stars</h5>
                <p className="card-text">Discover amazing talent from the WNBA.</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Home;
