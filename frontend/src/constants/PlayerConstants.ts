export interface PlayerData {
  name: string;
  nickname: string;
  description: string;
  position: string;
  team: string;
  height: string;
  additionalInfo: string;
  image: string;
}

export const lebronData: PlayerData = {
  name: "LeBron James",
  nickname: "King James",
  description: "Officially crowned GOAT after he got his son, Bronny, on the Lakers.",
  position: "Small Forward / Power Forward",
  team: "Los Angeles Lakers",
  height: "6'9\"",
  additionalInfo: "From Akron, Ohio",
  image: "/images/lebron.jpg"
};

export const caitlinData: PlayerData = {
  name: "Caitlin Clark",
  nickname: "CC",
  description: "High profile player who needs a bodyguard (teammate Sophie Cunningham) to protect her from the haters.",
  position: "Point Guard",
  team: "Indiana Fever",
  height: "6'0\"",
  additionalInfo: "From somewhere in the Midwest",
  image: "/images/caitlin.jpg"
};
