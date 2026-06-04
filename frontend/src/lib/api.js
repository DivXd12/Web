export async function getDoctors() {
    const r = await fetch("http://127.0.0.1:8000/doctors")
    return r.json()
}

export async function createAppointment(data) {
    await fetch("http://127.0.0.1:8000/appointments", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    })
}
