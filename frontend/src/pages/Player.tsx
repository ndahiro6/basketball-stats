import { PlayerData } from "../constants/PlayerConstants";

interface Props {
  player: PlayerData;
}

function RenderPlayer({ player }: Props) {
  return (
    <div className="container mt-4">
      <h1 className="mb-4">{player.name}</h1>
      <div className="d-flex gap-4 align-items-start">
        <div className="flex-shrink-0">
          <img
            src={player.image}
            alt={player.name}
            className="rounded shadow"
            style={{
              width: "375px",
              height: "225px",
              objectFit: "cover"
            }}
          />
        </div>

        <div className="flex-fill">
          <div className="card">
            <div className="card-body">
              <h5 className="card-title">{player.description}</h5>
              <ul className="list-group list-group-flush">
                <li className="list-group-item">Position: {player.position}</li>
                <li className="list-group-item">Team: {player.team}</li>
                <li className="list-group-item">Height: {player.height}</li>
                <li className="list-group-item">{player.additionalInfo}</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default RenderPlayer;
