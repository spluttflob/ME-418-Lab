"""
@file profile.py
  This is a version of ME418 code 'profile.py' which doesn't use numpy
  for testing. It still uses matplotlib for testing, so it must be tested
  on a PC. It can be imported and used on a Nucleo.
"""


def trapz_profile_length(omega_ss, t_acc, t_ss, t_stop, delta_t):
    """ Function which computes the length of a trapezoidal profile.
    """
    t_total = 2 * t_acc + t_ss + t_stop
    return int(t_total // delta_t) + 2


def trapz_profile_gen(omega_ss, t_acc, t_ss, t_stop, delta_t):
    """ Generator which gives setpoints along a trapezoidal profile as it runs.
        t_acc, t_ss and t_stop must be a multiple of delta_t.
    """
    for i in range(trapz_profile_length(omega_ss, t_acc, t_ss, t_stop, delta_t)):

        # WRITE YOUR CODE HERE to calculate t and omega, and generate the
        # required profile


        yield t, omega


# ----------------------- Test code runs on PC only ---------------------------
if __name__ == '__main__':
    from matplotlib import pyplot as plt

    # Run a complete profile at once. The profile generator will return
    # setpoints one at a time when used on the microcontroller in real time
    profile = list(trapz_profile_gen(5, 1, 1, 1, 0.2))

    # The profile contains tuples (t, omega).  Make lists containing all the t
    # values and all the omega values for plotting
    ts = [item[0] for item in profile]
    omegas = [item[1] for item in profile]

    plt.plot(ts, omegas, '.')
    plt.xlabel("Time (s)")
    plt.ylabel("Speed (zoomies)")
    plt.show()
