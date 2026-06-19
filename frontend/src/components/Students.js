import { useEffect, useState } from "react";
import api from "../services/api";

function Students() {

  const [students, setStudents] = useState([]);

  useEffect(() => {
    api.get("/students")
      .then((res) => {
        setStudents(res.data);
      });
  }, []);

  return (
    <div>

      <h2>Students</h2>

      {students.map(student => (
        <div key={student.id}>
          <h4>{student.name}</h4>
          <p>{student.email}</p>
          <p>{student.course}</p>
        </div>
      ))}

    </div>
  );
}

export default Students;