import React from 'react';
import styles from './AirportSelector.module.css';

interface Airport {
  code: string;
  name: string;
}

interface AirportSelectorProps {
  airports: Airport[];
  selectedAirport: string;
  onChange: (value: string) => void;
}

export const AirportSelector: React.FC<AirportSelectorProps> = ({
  airports,
  selectedAirport,
  onChange,
}) => {
  return (
    <div className={styles.airportSelector}>
      <select
        value={selectedAirport}
        onChange={(e) => onChange(e.target.value)}
        className={styles.select}
      >
        {airports.map((airport) => (
          <option key={airport.code} value={airport.code}>
            {airport.code}
          </option>
        ))}
      </select>
    </div>
  );
};
